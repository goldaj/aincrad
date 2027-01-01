"""Mesurer un chemin continu dans les GLB sectorisés d'une galerie."""
from argparse import ArgumentParser
from itertools import pairwise
from math import ceil
import json
from pathlib import Path
import zlib

import numpy as np
from surfaces import surfaces,verifier_surfaces
from degagements_quartiers import instances
from galeries_plan import VOIES,GOSKAI,axes,bouches

RACINE=Path(__file__).resolve().parents[2]


def recoupe(triangle,dim):
    """Intersection exacte d'un triangle et du prisme oblique de passage."""
    poly=list(triangle)
    for k,sign,h in dim:
        if not poly:
            return False
        suite=[]
        a=poly[-1]
        for b in poly:
            avant=sign*(a[k]-h)>=0.
            apres=sign*(b[k]-h)>=0.
            if avant!=apres:
                suite.append(a+(b-a)*((h-a[k])/(b[k]-a[k])))
            if apres:
                suite.append(b)
            a=b
        poly=suite
    return bool(poly)


class Chemins:
    """L'axe et sa chaussée sont testés indépendamment du choix des maillages."""
    def __init__(self,lignes,joints=None):
        self.ids=[]
        a,b,rayons,hauteurs=[],[],[],[]
        for cle,chemin,largeur,haut in lignes:
            if len(chemin)<2:
                raise ValueError(f"{cle} · axe vide")
            for i,(p,q) in enumerate(pairwise(chemin)):
                self.ids.append((cle,i))
                a.append(p)
                b.append(q)
                rayons.append(largeur*.5)
                hauteurs.append(haut)
        self.rayons=np.asarray(rayons)
        self.hauteurs=np.asarray(hauteurs)
        a,b=np.asarray(a,float),np.asarray(b,float)
        self.debuts=a
        self.longueurs=np.linalg.norm((b-a)[:,::2],axis=1)
        pentes=(b-a)[:,1]/self.longueurs
        if not np.isfinite(pentes).all() or abs(pentes).max()>.2:
            raise ValueError("Pente ou longueur invalide")
        dx,dz=((b-a)[:,::2]/self.longueurs[:,None]).T
        zero=np.zeros_like(dx)
        # Coordonnées locales s, hauteur au-dessus du radier, latérale.
        self.reperes=np.stack([np.stack([dx,-dx*pentes,-dz],axis=1),
                              np.stack([zero,zero+1.,zero],axis=1),
                              np.stack([dz,-dz*pentes,dx],axis=1)],axis=1)
        self.min=np.minimum(a,b)-self.rayons[:,None]
        self.max=np.maximum(a,b)+self.rayons[:,None]
        self.min[:,1]=np.minimum(a[:,1],b[:,1])-.182
        self.max[:,1]=np.maximum(a[:,1],b[:,1])+self.hauteurs
        self.extremites={}
        for identifiant,(bout,normale) in (joints or {}).items():
            k=self.ids.index(identifiant)
            # Un joint oblique ne tombe pas sur la perpendiculaire au tronçon.
            # Projeter la dernière sonde latérale sur le seuil convenu.
            vitesse=self.reperes[k,::2,0]
            cote=self.reperes[k,::2,2]
            self.extremites[k]=(bout,-float(cote@normale)/float(vitesse@normale))
        self.supports=[[] for _ in self.ids]
        self.total=0

    def examiner(self,nom,appui,tri):
        self.total+=len(tri)
        if not len(tri):
            return
        bas,haut=tri.min(axis=(0,1)),tri.max(axis=(0,1))
        candidats=np.flatnonzero((self.min<=haut).all(axis=1)&(self.max>=bas).all(axis=1))
        if not len(candidats):
            return
        mn,mx=tri.min(axis=1),tri.max(axis=1)
        for k in candidats:
            m=(mn<=self.max[k]).all(axis=1)&(mx>=self.min[k]).all(axis=1)
            if not np.any(m):
                continue
            t=(tri[m]-self.debuts[k])@self.reperes[k]
            y0,y1=t[:,:,1].min(axis=1),t[:,:,1].max(axis=1)
            if appui:
                self.supports[k].append(t[(y0<.151)&(y1>-.151)])
            r,h,l=self.rayons[k],self.hauteurs[k],self.longueurs[k]
            t=t[(y0<=h)&(y1>=.087)]
            if not len(t):
                continue
            m=(t[:,:,0].min(axis=1)<=l)&(t[:,:,0].max(axis=1)>=0.)
            m&=(t[:,:,2].min(axis=1)<=r)&(t[:,:,2].max(axis=1)>=-r)
            limites=((0,1,0.),(0,-1,l),(2,1,-r),(2,-1,r),(1,1,.087),(1,-1,h))
            for face in t[m]:
                if recoupe(face,limites):
                    raise ValueError(f"{self.ids[k]} · passage obstrué par {nom} · {face.round(3)}")

    def sondes(self,pas=.35,ignorer_longueur=()):
        """Tester le centre et les deux côtés, sans remplacer un appui absent par le terrain."""
        total=0
        maxi=0.
        for k,l in enumerate(self.longueurs):
            if not self.supports[k]:
                raise ValueError(f"{self.ids[k]} · secteur non chargé")
            t=np.concatenate(self.supports[k])
            a,b,c=t.transpose(1,0,2)
            u,v=b-a,c-a
            det=u[:,0]*v[:,2]-u[:,2]*v[:,0]
            m=np.abs(det)>1.e-10
            a,u,v,det=a[m],u[m],v[m],det[m]
            for lat in (-self.rayons[k]+.061,0.,self.rayons[k]-.061):
                bornes=[0.,l]
                if k in self.extremites:
                    bout,ecart=self.extremites[k]
                    bornes[bout]+=lat*ecart
                axe=np.linspace(*bornes,ceil(l/pas)+1)
                j=((axe[:,None]-a[:,0])*v[:,2]-(lat-a[:,2])*v[:,0])/det
                b=((lat-a[:,2])*u[:,0]-(axe[:,None]-a[:,0])*u[:,2])/det
                y=a[:,1]+j*u[:,1]+b*v[:,1]
                dedans=(j>=-.00014)&(b>=-.00014)&(j+b<=1.00014)
                erreur=np.where(dedans,np.abs(y),np.inf).min(axis=1,initial=np.inf)
                if erreur.max()>.081:
                    i=int(erreur.argmax())
                    raise ValueError(f"{self.ids[k]} · appui à reprendre à {axe[i]:.2f} / {lat:.3f} · écart {erreur[i]:.3f}")
                total+=len(axe)
                maxi=max(maxi,float(erreur.max()))
        garder=[k for k,(nom,i) in enumerate(self.ids) if nom not in ignorer_longueur]
        print(f"{len(garder)} tronçons, {total} appuis, écart latéral en hauteur ≤ {maxi:.4f} m, "
              f"{self.longueurs[garder].sum():.2f} m en plan")

def terrain(jeu,mesure,appui=False):
    monde=jeu/"monde" if (jeu/"monde/stachion.bin").exists() else jeu
    registre=json.loads((monde/"stachion.json").read_text(encoding="utf-8"))
    tailles=registre["taille"]
    with (monde/"stachion.bin").open("rb") as f:
        for index,valeur in registre["secteurs"].items():
            j,i=divmod(int(index),registre["cote"])
            debut=(np.array([i,j])-registre["cote"]*.5)*tailles
            m=(mesure.max[:,::2]>=debut).all(axis=1)&(mesure.min[:,::2]<=debut+tailles).all(axis=1)
            if not np.any(m):
                continue
            adresse,taille,_,n,ni=valeur[:5]
            f.seek(adresse)
            contenu=zlib.decompress(f.read(taille))
            sommets=np.frombuffer(contenu,"<f4",n*3).reshape(-1,3)
            idx=np.frombuffer(contenu,"<i4",ni,20*n).reshape(-1,3)
            # Une tuile peut porter des milliers de faces étrangères aux voies.
            t=sommets[idx]
            y0,y1=mesure.min[m,1].min(),mesure.max[m,1].max()
            t=t[(t[:,:,1].min(axis=1)<y1)&(t[:,:,1].max(axis=1)>y0)]
            mesure.examiner("relief "+index,appui,t)


def raccorder(mesure,jeu,nom,controle=False):
    d=json.loads((jeu/"monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    chantier=d["chantiers"][nom]
    for cle in chantier["lots"]:
        fichier=jeu/f"art/stachion/{cle}.glb"
        if controle:
            verifier_surfaces(fichier)
        for objet,pts,indices,_ in surfaces(fichier):
            mesure.examiner(objet,objet.startswith("Appuis"),pts[indices])
    for objet,contact,t in instances(jeu,"stachion",nom):
        mesure.examiner(objet,contact,t)


def verifier(jeu,source,numeros,relief,goskai=None):
    traces=json.loads((source/"donnees/traces.json").read_text(encoding="utf-8-sig"))
    entites=traces["voies"]
    voies=[v["trace"] for v in entites]
    donnees=axes(voies)
    sections=[]
    joints={}
    for n in numeros:
        axe=donnees[n]
        morceaux=[axe]
        if n==5:
            a,b=GOSKAI
            morceaux=[axe[:a+1],axe[b:]]
            # Les deux lèvres et les dernières travées assurent aussi le gabarit
            # de raccord, en gardant 5 mm de marge sur le parement.
            sections.extend((("sas A",axe[a-1:a+1],6.99,4.995),
                             ("sas B",axe[b:b+2],6.99,4.995)))
            t=np.asarray(voies[n])
            joints[("5.0",a-1)]=(1,t[a+1]-t[a])
            joints[("5.1",0)]=(0,t[b]-t[b-1])
            joints[("sas A",0)]=joints[("5.0",a-1)]
            joints[("sas B",0)]=joints[("5.1",0)]
        for k,morceau in enumerate(morceaux):
            sections.append((f"{n}.{k}",morceau,entites[n]["largeur"],2.48))
    mesure=Chemins(sections,joints)
    raccorder(mesure,jeu,"GaleriesStachion",True)
    mesure.sondes(ignorer_longueur=('sas A','sas B'))
    if relief is not None:
        terrain(relief,mesure)
        print("Ouvertures et couverture du relief vérifiées")
        approches=[(f"{n}.{i}",[[x-4*u,y,z-4*v],[x,y,z]],5.6,2.48)
                   for n,i,x,y,z,u,v in bouches(voies) if n in numeros]
        if approches:
            dehors=Chemins(approches)
            raccorder(dehors,jeu,"GaleriesStachion")
            terrain(relief,dehors,True)
            dehors.sondes()
    if goskai is not None and 5 in numeros:
        a,b=GOSKAI
        raccord=Chemins([("entrée",donnees[5][a-2:a+3],5.,2.48),
                         ("sortie",donnees[5][b-2:b+3],5.,2.48)])
        raccorder(raccord,jeu,"GaleriesStachion")
        raccorder(raccord,goskai,"GoskaiStachion")
        raccord.sondes()


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--jeu",type=Path,default=RACINE/"jeu")
    parser.add_argument("--carte",type=Path,default=RACINE/"docs/cartes/006-v1")
    parser.add_argument("--voies",nargs="+",type=int,choices=VOIES,default=list(VOIES))
    parser.add_argument("--terrain",type=Path,help="Dossier jeu où le relief a reçu ses nouvelles bouches")
    parser.add_argument('--goskai',type=Path,help='Dossier jeu où le chantier GoskaiStachion est disponible')
    args=parser.parse_args()
    verifier(args.jeu,args.carte,args.voies,args.terrain,args.goskai)
