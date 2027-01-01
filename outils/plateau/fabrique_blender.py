"""Volumes et fiches de pose des plateaux. À exécuter dans Blender.

Les mêmes mètres donnent la position des seuils, le contact, le modèle et
la lumière. Un lot contient les volumes voisins ou les modèles d'un même
métier. Ne jamais réunir toute la vallée dans une seule boîte de visibilité.
"""
from __future__ import annotations

import json
from math import atan2, cos, sin, tau, pi, ceil, sqrt
from pathlib import Path
from random import Random
import sys

from ensembles_blender import preparer, livrer, ROOT, anneau, radial
from maillage import (Lot,V,X,Y,Z,AXES,rotation,melange,PLEIN,TUILE,BOIS,CHAUX,BLOC,
                      TRONC,VITRE,LAMPE,ARDOISE,LAITON,FRUIT,GRÈS,ÉTOFFE,GRAVURE,CUIVRE,
                      TERRE,ÉMAIL,FEU,CHAUME,ROC,MOUSSE,FER,TOILE,SILEX,LIMBE,PETALE)

OR="d5a252"
IVOIRE="eee3c5"
JADE="358a86"
FER_NOIR="364153"
FONCE="65402f"
CHENE="af7349"
CORDAGE="c19a67"
ECRU="f4dfaa"
MER="356c77"


def premier_montant(lot,p,modele,*dimensions):
    """Un seul montant à la jonction de deux lisses du même maillage.

    Coordonnées exactes, sans arrondi qui réunirait des départs voisins.
    La lame de contact et les traverses restent propres à chaque travée.
    """
    if not hasattr(lot,"_montants"):
        lot._montants=set()
    cle=(modele,tuple(p),dimensions)
    if cle in lot._montants:
        return False
    lot._montants.add(cle)
    return True

SEL="d8cdbb"
CENDRE="9d9398"
POUSSIERE="baa99a"
GAZE="b7c1bc"
PLIS=("b8aa9b","d1c5af","c6b8a8","c3c0b7","beb1a0","c9c4b5")


def losange_creux(o,centre,u,v,normal,exterieur,interieur,ep,ton,mat):
    """Quatre côtés à onglet, même avec deux diagonales de longueurs différentes."""
    avant=normal*ep
    coins=(u,v,-u,-v)
    for i,a in enumerate(coins):
        b=coins[(i+1)%4]
        p,q=centre+a*exterieur[i%2],centre+b*exterieur[1-i%2]
        r,s=centre+a*interieur[i%2],centre+b*interieur[1-i%2]
        o.face([p+avant,q+avant,s+avant,r+avant],ton,mat)
        o.face([p-avant,r-avant,s-avant,q-avant],ton,mat)
        o.face([p-avant,q-avant,q+avant,p+avant],ton,mat)
        o.face([r-avant,r+avant,s+avant,s-avant],ton,mat)


def point(x,y,z):
    return V((x,y,z))


def equerre(u):
    return u,Y,u.cross(Y)


def disque(o,p,v,r,h,ton,mat=GRÈS,n=16):
    o.fut(p-v*h*.5,p+v*h*.5,r,r,ton,mat,n)


def pale(o,p,u,v,a,b,ton,mat=PLEIN,**options):
    i,j=u*a*.5,v*b*.5
    o.face([p-i-j,p+i-j,p+i+j,p-i+j],ton,mat,**options)


def ruban(o,a,b,v,w,t,mat=BOIS):
    delta=v*w*.5
    o.face([a-delta,b-delta,b+delta,a+delta],t,mat)


def cintre(o,p,u,v,rayon,levee,largeur,fond,ton,mat=GRÈS,n=24,depart=0.,fin=pi,
           claveaux=False,cle=0.):
    """Intrados, deux faces et extrados. p au centre de la ligne des naissances."""
    def profil(angle,extra=0.):
        return p+u*((rayon+extra)*cos(angle))+Y*((levee+extra)*sin(angle))
    for j in range(n):
        a,b=[depart+(k/n)*(fin-depart) for k in (j,j+1)]
        saillie=cle if j==n//2 else 0.
        teinte=melange(ton,1.+.139*sin(2.309*j)) if claveaux else ton
        if claveaux:
            a+=.0052/rayon
            b-=.0052/rayon
        z=v*(fond*.5+saillie)
        i,j0,k,l=profil(a),profil(b),profil(b,largeur+saillie),profil(a,largeur+saillie)
        o.face([i+z,j0+z,k+z,l+z],teinte,mat)
        o.face([l-z,k-z,j0-z,i-z],teinte,mat)
        o.face([i-z,j0-z,j0+z,i+z],melange(teinte,.69),mat)
        o.face([l+z,k+z,k-z,l-z],teinte,mat)
        if claveaux or j==0: o.face([i-z,i+z,l+z,l-z],teinte,mat)
        if claveaux or j==n-1: o.face([j0+z,j0-z,k-z,k+z],teinte,mat)


def cable(o,a,b,creux,r=.032,ton=CORDAGE,n=13,brins=0):
    """Flèche de la corde suspendue, avec haussières en spirale au premier plan."""
    pts=[a.lerp(b,k/n)-Y*(4.*creux*(k/n)*(1.-k/n)) for k in range(n+1)]
    o.courbe(pts,r,ton,BOIS,6,lisser=True)
    if brins:
        u=(b-a).cross(Y).normalized()
        for i in range(brins):
            ligne=[]
            for j in range(n*3+1):
                t=j/(3*n)
                a0=t*11.*tau+i*tau/brins
                ligne.append(a.lerp(b,t)-Y*(4.*creux*t*(1.-t))+r*.79*(cos(a0)*u+sin(a0)*Y))
            o.courbe(ligne,r*.325,melange(ton,.62+.24*i),BOIS,4,lisser=True)


def feuille(o,p,axe,cote,ton,vent=14.,mat=LIMBE):
    h=p+axe*.48+Y*cote.length*.335
    a,b=h+cote,h-cote
    pointe=p+axe
    dessous=melange(ton,.694)
    o.face([p,b,pointe,h+Y*cote.length*.11],ton,mat,[(.5,0.),(0.,.48),(.5,1.),(.5,.46)],
           vent=vent,tons=[dessous,ton,melange(ton,1.31),ton])
    o.face([p,h+Y*cote.length*.11,pointe,a],ton,mat,[(.5,0.),(.5,.46),(.5,1.),(1.,.48)],
           vent=vent,tons=[dessous,ton,melange(ton,1.39),ton])


def corolle(o,p,u,v,rayon,ton,mat=PETALE,nb=6,bouton="ffbb36",relief=False):
    """Ligules arrondies. Courbure réelle et disque jaune bombé au premier plan."""
    axe=u.normalized()
    n=axe.cross(v).normalized()
    if n.y<0.: n=-n
    b=n.cross(axe)
    R=rayon
    for i in range(nb):
        a=tau*(i+.319)/nb+.036*sin(i*3.1)
        d=axe*cos(a)+b*sin(a)
        l=b*cos(a)-axe*sin(a)
        r=R*(.945+.085*cos(i*1.831))
        w=r*min(.368,1.951/nb)
        c0=p+d*R*.096
        h=r*(.219+.117*sin(2.396*i))
        t=melange(ton,1.+.139*cos(2.17*i))
        pts=[c0-l*w*.272,p+d*r*.57-l*w+n*h*.68,
             p+d*r*.876-l*w*.81+n*h,p+d*r*1.01-l*w*.266+n*h*.932,
             p+d*r*.984+l*w*.452+n*h*1.077,p+d*r*.833+l*w*.93+n*h*1.157,
             p+d*r*.55+l*w+n*h*.81,c0+l*w*.271]
        uv=[(.35,.03),(.0,.48),(.121,.831),(.358,1.),(.671,.968),
            (.921,.817),(1.,.51),(.65,.03)]
        if relief:
            centre=p+d*r*.59+n*h*.319
            for k in range(0,8,2):
                ix=[k,(k+1)%8,(k+2)%8]
                o.face([centre]+[pts[m] for m in ix],t,mat,
                       [(.5,.53)]+[uv[m] for m in ix],vent=15.)
        else:
            o.face(pts,t,mat,uv,vent=15.)
    def epice(k):
        a=tau*k/10
        return p+(axe*cos(a)+b*sin(a))*R*.246+n*R*.044
    for i in range(10):
        o.face([epice(i),epice(i+1),p+n*R*.21],melange(bouton,.97+.13*sin(i*1.72)),FRUIT)
        if relief:
            q=epice(i).lerp(p+n*R*.21,.418)
            o.fut(q,q+n*R*.063,R*.034,R*.048,"ffdc47",FRUIT,4,cap=False)


def rosace(o,p,u,v,rayon,ton,mat=ÉMAIL,nb=6,bouton=OR):
    normal=u.cross(v)
    for k in range(nb):
        a=tau*k/nb
        q=u*cos(a)+v*sin(a)
        z=-u*sin(a)+v*cos(a)
        b=p+q*rayon
        t=p+q*(rayon*.44)+normal*.067*rayon
        o.face([p,t-z*.185*rayon,b,t+z*.185*rayon],ton,mat,
               # Le canal de couleur d'un pétale pilote le vent du tissu.
               # Une broderie au sol ou sur une page doit rester cousue.
               [(.5,.0),(.0,.56),(.5,1.),(1.,.56)],vent=.0 if mat in (ÉTOFFE,TOILE,GRAVURE) else 15.)
    disque(o,p+normal*(.053*rayon),normal,rayon*.183,rayon*.156,bouton,LAITON,8)


def lanterne(o,p,u=X,e=1.,verre="ffdb83",ton=FER_NOIR):
    """Un vitrage bombé, les montants, le chapeau gaufré et la bélière."""
    v=u.cross(Y)
    for h,r,r2,d,mat,col in [(-.185,.08,.173,.124,FER,ton),(-.137,.148,.179,.324,LAMPE,verre),
                              (.034,.179,.247,.04,LAITON,OR),(.119,.238,.035,.176,FER,ton)]:
        a=p+Y*(e*h)
        o.fut(a-Y*e*d*.5,a+Y*e*d*.5,r*e,r2*e,col,mat,8)
    for k in range(8):
        d=u*cos(k*tau/8)+v*sin(k*tau/8)
        o.poutre(p+(d*.153-Y*.282)*e,p+(d*.181+Y*.036)*e,.019*e,ton,FER)
        o.poutre(p+(d*.235+Y*.048)*e,p+(d*.031+Y*.21)*e,.013*e,OR,LAITON)
    disque(o,p-Y*.297*e,Y,.169*e,.039*e,OR,LAITON)
    disque(o,p-Y*.339*e,Y,.061*e,.076*e,ton,FER)
    anneau(o,p+Y*.248*e,u,Y,.05*e,.012*e,OR,LAITON,10)


class Fabrique:
    """Garder la pose éditable et déclarer la portée géographique réelle."""
    def __init__(self, nom, plateau, cible):
        self.nom=nom
        self.plateau=plateau
        self.cible=Path(cible)
        self.materiaux=preparer()
        self.lots={}
        self.banques=set()
        self.limites={}
        self.lumieres=[]
        self.sources=[]
        self.instances={}
        self.r=Random(1706+sum((i+15)*ord(v) for i,v in enumerate(nom)))

    def lot(self, cle, nom, groupe=None,modele=False):
        if any(o.name==nom for objets in self.lots.values() for o in objets):
            raise ValueError(f"Nom déjà employé dans {self.nom} · {nom}")
        g=Lot(nom,groupe=groupe or cle.capitalize())
        if modele: self.banques.add(cle)
        return g

    def contact(self,cle,nom):
        return self.lot(cle,"Appuis"+nom,"Contacts")

    def ajouter(self, cle, *objets):
        for o in objets:
            if not o.faces: continue
            if self.plateau=="rovia":
                # L'exporteur inverse V. Les enseignes souples du plateau
                # ont un débattement nominal inférieur au mètre. Les codes
                # 13 à 15 des feuilles doivent rester sur les végétaux.
                for mat,inv in o.uv2:
                    if mat in (ÉTOFFE,TOILE,GRAVURE) and not abs(1.-inv)<=1.:
                        raise ValueError(f"{self.nom} · {o.nom} · vent textile {1.-inv} m")
            if cle not in self.banques:
                b=self.limites.setdefault(cle,[1.e6,1.e6,-1.e6,-1.e6])
                x=[p[0] for p in o.sommets]
                z=[-p[1] for p in o.sommets]
                b[0]=min(b[0],round(min(x)-.02,2))
                b[1]=min(b[1],round(min(z)-.02,2))
                b[2]=max(b[2],round(max(x)+.02,2))
                b[3]=max(b[3],round(max(z)+.02,2))
            self.lots.setdefault(cle,[]).append(o.finir(self.materiaux))

    def pose(self,banque,nom,p,angle=0.,e=1.,distance=0):
        s=(e,e,e) if isinstance(e,(int,float)) else tuple(e)
        if min(s)<=0: raise ValueError("Échelle négative")
        cellule=f"{int(p.x//76)}_{int(p.z//76)}"
        lignes=self.instances.setdefault(banque,{}).setdefault(cellule,{}).setdefault(nom,{})
        lignes.setdefault(str(distance),[]).extend(round(v,5) for v in (*p,angle,*s))

    def eclairer(self,p,couleur,rayon,energie,vacille=0.):
        self.lumieres.append([*(round(v,3) for v in p),couleur,rayon,energie,vacille])

    def source(self,p,distance,volume):
        self.sources.append([*(round(v,3) for v in p),distance,volume])

    def finir(self,centre,distance=31.,**annexes):
        masques=("Contacts",) if any(o.name.startswith("Appuis") for objets in self.lots.values() for o in objets) else ()
        livrer(self.nom,self.plateau,self.lots,(centre[0],-centre[2],centre[1]),distance,masques)
        fichier=self.cible/f"jeu/monde/quartiers_{self.plateau}.json"
        fichier.parent.mkdir(parents=True,exist_ok=True)
        registre=json.loads(fichier.read_text(encoding="utf-8")) if fichier.exists() else {}
        sources=registre.get("chantiers",{})
        sources[self.nom]=dict(lots=self.limites,lumieres=self.lumieres,sources=self.sources,
                               instances=self.instances,**annexes)
        f={"format":"aincrad.quartiers/1","chantiers":sources}
        fichier.write_text(json.dumps(f,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n",
                           encoding="utf-8",newline="\n")
        print(self.nom,"contacts et portées enregistrés",flush=True)
