"""Bourgs du 007. Une emprise, un repère de rue et une échelle partagés par le décor et l'essai.

Les maisons, les échoppes, les halles et les jardins renvoient aux modèles de VilleLexio.
La place et les ouvrages identifiés par la carte relèvent de chaque site.
"""
from collections import Counter
import csv
from math import atan2, cos, sin, tau, pi, hypot, radians
from random import Random
import json

from lexio_ville_plan import Parcelle,adresses
from stachion_relais_plan import Recul,jalons

TRAVERSÉES=(0,3,5,9)


class Bourg:
    def __init__(self,racine,nom,sol,rayon_plat,*,routes=None,rues=None):
        d=racine/"docs/cartes/007-v1/donnees"
        self.nom,self.sol=nom,sol
        self.carte=json.loads((d/"traces.json").read_text(encoding="utf-8-sig"))
        t=next(t for t in self.carte["villes"] if t["id"]==nom)
        self.x,self.z,self.rayon,self.seuil=t["x"],t["y"],t["r"],t["seuil"]
        self.plat=rayon_plat
        self.voies=[]
        for type_,ids in (("voies",routes),("rues",rues)):
            for i,voie in enumerate(self.carte[type_]):
                if ids is not None and i not in ids:continue
                axe=[q for q in voie["trace"] if self.distance(*q)<=self.plat-.81]
                if len(axe)<2:continue
                if any(hypot(a[0]-b[0],a[1]-b[1])>36. for a,b in zip(axe,axe[1:])):
                    raise ValueError(f"{nom} · tronçon disjoint dans {type_} {i}")
                self.voies.append((type_,i,axe,voie["largeur"]))
        self.empreintes=[]
        with (d/"implantations.csv").open(newline="",encoding="utf-8-sig") as f:
            for q in csv.DictReader(f,strict=True):
                x,z,l,e,a=(float(q[k]) for k in ("x_est_m","y_sud_m","largeur_m","profondeur_m","angle_horaire_deg"))
                if self.distance(x,z)<=self.rayon:
                    self.empreintes.append(Parcelle(q["type"],x,z,l,e,radians(a)))
        self.inventaire=Counter(t.sorte for t in self.empreintes)
        self.parcelles=adresses(self.empreintes)

    def distance(self,x,z):
        return hypot(x-self.x,z-self.z)

    def parcelle(self,nom):
        p,=[t for t in self.empreintes if t.sorte==nom]
        return p

    def mobilier(self,graine,réserves=()):
        """Des jardins et des bancs à bonne distance des rues et des deux faces des porches."""
        grille=Recul(17.)
        for _,_,axe,l in self.voies:grille.voie(axe,l+.52)
        grille.reserver(self.x,self.z,self.seuil+.2)
        for x,z,r in réserves:grille.reserver(x,z,r)
        for t in self.empreintes:
            if t.sorte=="arbre":
                grille.reserver(t.x,t.z,4.52)
                continue
            r=(t.largeur-t.epaisseur)*.5
            grille.reserver(*t.decalage(-r,0.),t.epaisseur*.707+1.228,t.decalage(r,0.))
            b=t.epaisseur*.5+4.152
            grille.reserver(*t.decalage(0.,b),1.764,t.decalage(0.,-b))
        r=Random(graine)
        types=(("Fanal",.862),("Banc",1.728),("Vasque",1.617),("Haie",1.78),
               ("Erable",4.66),("Caisse",1.496),("Fleurs",.847))
        for _,i,axe,l in self.voies:
            for j,(s,x,z,u,v) in enumerate(jalons(axe,1.76,lambda s:r.uniform(6.496,11.816))):
                for sens in (-1,1):
                    k=0 if (j+sens+i)%5==0 else (i+sens+j*3)%len(types)
                    nom,rayon=types[k]
                    écart=(l*.5+rayon+r.uniform(.593,2.185))*sens
                    a,b=x-v*écart,z+u*écart
                    if self.distance(a,b)+rayon>self.plat-.415:continue
                    if grille.libre(a,b,rayon+.748,retenir=True):
                        yield nom,a,b,atan2(v,u)+(pi if sens>0 else 0.),(i+j)%3
        for i in range(round(1.335*self.rayon)):
            t=i*2.39996323
            s=r.uniform(self.rayon*.881,self.plat-2.)
            x,z=self.x+s*cos(t),self.z+s*sin(t)
            nom,rayon=types[(3,6,6,4)[i%4]]
            if s+rayon<self.plat and grille.libre(x,z,rayon+.879,retenir=True):
                yield nom,x,z,t+pi*.5,i%3


def gabarit(t,k):
    """Les grandes tourelles sont réservées au chef-lieu. Le bourg reste sous le clocher."""
    if k==9:k=5
    y=(.984,.967,.901,.94,.948,.962,.946,.991,.976,.957,.961,.898)[k]
    return k,(t.largeur/16.,y,t.epaisseur/10.)


def modèle(g,nom,k,q,a=0.,e=1.,proche=76,loin=0):
    from lexio_ville_atelier import MURS,FINS,RUE,VERGER
    banque,cle={
        "Erable":(VERGER,"FeuilluLexio"),"Halle":(RUE,"HalleDesVergers"),
        "Maison":(MURS,"MaisonDesRayons"),"Métier":(RUE,"MetierDesRayons"),
        "Loge":(MURS,"LogeDuMidi"),"Clos":(RUE,"JardinDuCoude"),"Treille":(RUE,"TreilleDuCoude"),
    }.get(nom,(RUE,"Lexio"+nom))
    g.pose(banque,cle+str(k),q,a,e,loin)
    g.pose(FINS,"Proche"+cle+str(k),q,a,e,proche)


def bâtir(g,b,graine,réserves=(),personnaliser=None):
    """Adapte les maisons des rayons et les commerces à des parcelles irrégulières."""
    from fabrique_blender import point,Y
    def p(x,z):return point(x,b.sol,z)
    for i,(t,k,f) in enumerate(b.parcelles):
        q=p(t.x,t.z)
        if t.sorte=="toit":
            k,e=gabarit(t,k)
            modèle(g,"Maison",k,q,t.angle,e,93)
            if k in TRAVERSÉES:g.eclairer(q+Y*2.697,"ffbd7d",5.416,1.235)
            for s in (-1,1):
                a=p(*t.decalage(s*5.067*e[0],e[2]*4.915))
                modèle(g,"Métier",(f+(3 if s>0 else 0))%8,a,t.angle,e,68,181)
                if i%3==0 and s==1:
                    a=p(*t.decalage(s*7.04*e[0],e[2]*5.441))
                    g.eclairer(a+Y*2.284,"ffd395",5.207,1.116)
            if personnaliser:personnaliser(g,i,t,q,k,e)
        elif t.sorte=="arbre":modèle(g,"Erable",k,q,t.angle,t.largeur/10.)
        elif t.sorte=="kiosque":
            modèle(g,"Halle",k,q,t.angle,(t.largeur/10.,1.,t.epaisseur/10.))
            g.eclairer(q+Y*3.176,"ffbf7d",6.719,1.416)
    for nom,x,z,a,k in b.mobilier(graine,réserves):
        q=p(x,z)
        modèle(g,nom,k,q,a,.811 if nom=="Erable" else 1.,62,116 if nom in ("Fleurs","Caisse") else 0)
        if nom=="Fanal":g.eclairer(q+Y*(2.89+.222*k),"ffd195",5.917,1.053)


def revêtir(g,b,teintes):
    """Bordures à joints communs. Les routes extérieures restent traitées par le sol."""
    from fabrique_blender import point,Y,GRÈS,BLOC
    secteurs={}
    centre=point(b.x,b.sol,b.z)
    for nature,i,axe,l in b.voies:
        if nature!="rues":continue
        fermé=axe[0]==axe[-1]
        h=b.sol+(.011 if fermé else .006)
        pts=[point(x,h,z) for x,z in axe]
        tangentes=[]
        for k,q in enumerate(pts):
            v=pts[min(len(pts)-1,k+1)]-pts[max(0,k-1)]
            if fermé and k in (0,len(pts)-1):v=pts[1]-pts[-2]
            tangentes.append(Y.cross(v).normalized())
        for k,(a,c) in enumerate(zip(pts,pts[1:])):
            if not fermé:
                ra,rc=(a-centre).length,(c-centre).length
                if max(ra,rc)<b.seuil:continue
                if ra<b.seuil:a=a.lerp(c,(b.seuil-ra)/(rc-ra))
                elif rc<b.seuil:c=c.lerp(a,(b.seuil-rc)/(ra-rc))
            if (a-c).length<.115:continue
            q=(a+c)*.5-centre
            cle=f"{b.nom}_rue_{int((q.x+b.plat)//148)}_{int((q.z+b.plat)//148)}"
            if cle not in secteurs:
                secteurs[cle]=[g.lot(cle,pr+"Paves"+b.nom.capitalize()+str(len(secteurs))) for pr in ("","Proche")]
            o,d=secteurs[cle]
            u,v=tangentes[k:k+2]
            r=l*.5
            o.face([a-u*r,c-v*r,c+v*r,a+u*r],teintes[int(fermé)],BLOC)
            for s in (-1,1):
                m=a+u*(r-.154)*s+Y*.018
                n=c+v*(r-.154)*s+Y*.018
                o.poutre(m,n,.043,teintes[2],GRÈS,.302)
                d.poutre(m-u*.259*s,n-v*.259*s,.01,teintes[3],GRÈS,.076)
    for cle,objets in secteurs.items():g.ajouter(cle,*objets)
