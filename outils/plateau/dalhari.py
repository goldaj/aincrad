"""Coupes de Dalhari et composition des seuils. Abscisses en mètres de l'atlas V2.

Les lignes de hauteur restent celles du nu. Les affleurements ajoutent des
aplombs sans relever les voies, dont les abords sont réservés au marcheur.
"""
from __future__ import annotations

from collections import defaultdict, Counter
import json
from math import atan2, cos, sin, tau, pi, hypot, floor
from pathlib import Path
import random
import re
import sys

import numpy as np

from terrain import CARTE, HORUNKA, MONDE, Terrain, local
from vestiges import SEUILS

TAILLE = 160
GRAINE = 41127


def rebord():
    # Lire la guide dans la fabrication au lieu d'entretenir un second contour.
    code = (CARTE.parent / "fabrication/relief.cjs").read_text(encoding="utf-8")
    points = code.split("const lip = [")[1].split("].map")[0]
    points = np.array(re.findall(r"\[(\d+), (\d+)\]", points), dtype=float)
    texte = (CARTE.parent / "fabrication/geographie.cjs").read_text(encoding="utf-8")
    cote = int(re.search(r"\bside = (\d+)", texte).group(1))
    u, v = ((points - 450) * (cote / 900)).T
    return lambda x: float(np.interp(x, u, v)) + 14*sin(x/67) + 11*cos(x/31)


class Parcours:
    """Réserver les axes par segments échantillonnés tous les 80 cm au plus."""
    def __init__(self):
        doc = json.loads((MONDE / "chemins.json").read_text(encoding="utf-8"))
        self.points = defaultdict(list)
        self.axes = {}
        for cle in doc["public"] + doc["ouvrages"]:
            ligne = np.array(doc["routes"][cle]) + HORUNKA
            self.axes[cle] = ligne
            for a, b in zip(ligne, ligne[1:]):
                n = max(1, int(np.ceil(np.linalg.norm(a-b)/.8)))
                for x, z in np.linspace(a,b,n+1):
                    self.points[floor(x/50),floor(z/50)].append([x,z])
        for cle in self.points:
            self.points[cle] = np.array(self.points[cle])

    def libre(self,x,z,rx,rz,a,retrait=2.8):
        rayon = max(rx,rz) + retrait
        for i in range(floor((x-rayon)/50),floor((x+rayon)/50)+1):
            for j in range(floor((z-rayon)/50),floor((z+rayon)/50)+1):
                if (i,j) not in self.points:
                    continue
                u,v = (self.points[i,j] - [x,z]).T
                d = ((u*cos(a)+v*sin(a))/(rx+retrait))**2 + ((v*cos(a)-u*sin(a))/(rz+retrait))**2
                if d.min()<1:
                    return False
        return True


def arrondir(*valeurs):
    return [round(float(k),4) for k in valeurs]


def pivoter(x,z,a):
    return x*cos(a)-z*sin(a), x*sin(a)+z*cos(a)


def libre_bati(x,z,rayon,obstacles):
    for u,v,w,d,c,s in obstacles:
        dx,dz=x-u,z-v
        if abs(dx)>rayon+w+d or abs(dz)>rayon+w+d:
            continue
        if not d:
            if hypot(dx,dz)<w+rayon:
                return False
        elif hypot(max(0,abs(dx*c+dz*s)-w), max(0,abs(dz*c-dx*s)-d))<rayon:
            return False
    return True


def abords_rezeru():
    """Volumes posés et passage depuis le pied de chaque porte vers la rue."""
    from itertools import chain
    from bati_plan import bourgs, maisons, PIERRES

    obstacles,acces=[],{}
    for p in chain(maisons(),bourgs()):
        if hypot(p.x+4072.,p.z-2726.)>=190.:
            continue
        for x,z,w,d,a,_,_ in p.obstacles:
            obstacles.append((*local(x,z),.5*w,.5*d,cos(a),sin(a)))
        if p.nom.startswith("Reze"):
            i,porte,_,_=PIERRES[p.x]
            acces[i]=(*local(*p.local(porte,8.35)),1.55,3.225,cos(p.angle),sin(p.angle))
    return obstacles,[acces[i] for i in range(len(PIERRES))]


def venelles_rezeru(acces):
    """Descendre de la voie au perron par les brèches entre les murs secs."""
    # Distance radiale et écart à la chaussée, dans le repère du pont.
    # Les deux dernières ruelles partagent un départ sur la culée extérieure.
    passages = (
        ((4880.874, -0.229), (4882.73, -7.2), (4882.94, -14.5), (4883.51, -18.7)),
        ((4885.713, -0.261), (4884.7, 5.4), (4883.31, 13.4), (4883.9, 19.1)),
        ((4900.231, -0.358), (4900.93, -6.86), (4900.63, -12.1)),
        ((4890.552, -0.293), (4892.69, 5.31), (4893.6, 13.74)),
        ((4909.661, -0.138), (4908.79, -7.21), (4911.34, -13.21), (4912.18, -21.7), (4912.64, -24.19)),
        ((4904.945, -0.249), (4906.5, 6.42), (4909.56, 11.31), (4911.39, 17.21), (4912.46, 21.44)),
        ((4969.708, 0.058), (4969.72, 7.23), (4969.41, 12.95), (4968.37, 16.032), (4964.51, 16.23), (4960.54, 16.45)),
        ((4969.708, 0.058), (4969.04, -6.31), (4968.38, -10.07), (4966.87, -13.76), (4964.37, -14.01)),
    )
    c, s = cos(.59), sin(.59)
    for axe, (x, z, _, _, dx, dz) in zip(passages, acces, strict=True):
        trace = [arrondir(*local(-r*c+v*s, r*s+v*c)) for r, v in axe]
        # Le seuil reste visible au bout du passage. Les derniers points
        # suivent la normale à la façade, avant la première contremarche.
        trace.extend(arrondir(x-dz*f, z+dx*f) for f in (3., 1.5, 0., -.75, -1.5))
        yield trace


class Bancs:
    def __init__(self):
        self.sol = Terrain()
        self.routes = Parcours()
        self.lots = defaultdict(list)
        self.masques = []
        self.nombre = Counter()

    def ajouter(self, nom, x, z, y, rx, rz, h, a, graine, retrait=1.0, case=None):
        u,v = local(x,z)
        if retrait>0:
            self.masques.append(arrondir(u,v,rx*retrait,rz*retrait,a))
        case = case or (floor(u/TAILLE),floor(v/TAILLE))
        self.lots[case].append([nom,graine,*arrondir(u,y,v,rx,rz,h,a)])
        self.nombre[nom] += 1

    def paroi(self, r, genre, x, z, rx, rz, taille, a, rayon=3.0):
        if hypot(x,z) > 4994 - max(rx,rz):
            return
        if not self.routes.libre(x,z,rx*1.14,rz*1.14,a,rayon):
            return
        if genre in ("gris","levre") and (hypot(x+3275,z+1142)<20+rx or hypot(x-2292,z+1592)<65+rx):
            return
        # Enterrer le pied jusque dans la face du talus qui regarde le chemin.
        p,q = pivoter(rx*.91,0.,a)
        s,t = pivoter(0.,rz*.91,a)
        u,v = local(x,z)
        niveau = self.sol.altitude(u+np.array([0,p,-p,s,-s]),v+np.array([0,q,-q,t,-t]))
        y = float(np.min(niveau)) - min(3.2,.23*taille+.24)
        haut = max(niveau[0]+taille, np.max(niveau)+.07*taille)
        self.ajouter(genre,x,z,y,rx,rz,haut-y,a,r.getrandbits(30),1.05)

    def couronne(self):
        r = random.Random(GRAINE)
        guide = rebord()
        x = -4900
        while x<4870:
            z = guide(x)
            ux = r.uniform(8.7,23.1)
            a = atan2(guide(x+12)-guide(x-12),24)
            x += ux*r.uniform(1.09,1.58)*cos(a)
            if abs(x+435)<135 or (abs(x+435)<195 and r.random()<.54):
                continue
            z = guide(x)+r.uniform(-7.,9.)
            v = r.uniform(7.,16.8)
            h = r.uniform(5.4,10.8)+sin(x/124)*2.1
            self.paroi(r,"levre",x,z,ux,v,h,a+r.uniform(-.17,.17))
            if r.random()<.73:
                p,q=pivoter(r.uniform(-.75,.75)*ux,v*r.uniform(.63,1.55),a)
                self.paroi(r,"schiste",x+p,z+q,ux*r.uniform(.28,.65),v*.48,h*r.uniform(.38,.93),a+.21)
            if r.random()<.33:
                p,q=pivoter(r.uniform(-.9,.9)*ux,v*r.uniform(1.54,2.25),a)
                self.paroi(r,"ardoise",x+p,z+q,ux*.33,v*.29,h*.31,a-.45)

    def canyon(self):
        # Sur les deux rives, interrompre les éperons à des rythmes différents.
        direct = np.vstack([self.routes.axes[k] for k in ("direct","nord-raccord")])
        direct = direct[(direct[:,1]<-551)&(direct[:,1]>-1650)]
        direct = direct[direct[:,1].argsort()]
        z0 = direct[:,1]
        ligne = lambda z: float(np.interp(z,z0,direct[:,0]))
        for signe in (-1,1):
            r = random.Random(GRAINE+70+signe)
            z = -1625.
            while z<-563:
                pente = (ligne(z+16)-ligne(z-16))/32
                angle = atan2(1,pente)
                col = max(.13,min(1,(-z-558)/242,(1659+z)/186))
                rythme = .55+.24*cos(z/63)+.25*sin(z/27+signe)
                d = 19.5+17*rythme+r.uniform(-6,4)
                longueur = r.uniform(6.,17.2)
                epaisseur = r.uniform(6.7,12.4)
                h = r.uniform(11,21)*col*(1+.24*sin(z/44+signe))
                x = ligne(z)+d*signe
                self.paroi(r,"defile",x,z,longueur,epaisseur,h,angle+r.uniform(-.14,.14))
                if r.random()<.74:
                    self.paroi(r,"schiste",x-signe*epaisseur*.81,z+3.1,longueur*.6,
                               epaisseur*.52,h*r.uniform(.23,.79),angle+signe*.34,2.9)
                if r.random()<.54:
                    self.paroi(r,"ardoise",x-signe*(epaisseur+3),z-3,longueur*.27,
                               epaisseur*.25,max(.6,h*.17),angle-.67,2.8)
                for _ in range(r.randint(1,4)):
                    dx=r.uniform(39,105)
                    u=ligne(z)+dx*signe
                    v=z+r.uniform(-14.,14.)
                    self.paroi(r,"gris",u,v,r.uniform(5,18.3),r.uniform(4.5,15.2),
                               max(1.6,h*(1.44-dx/128)*r.uniform(.59,1.18)),angle+r.uniform(-1.,1.))
                z += longueur*r.uniform(.91,1.59)

    def grottes(self):
        for haut,x0,z0,k,n in [(False,-3275,-1142,1,28),(True,-3117,-1483,-1,18)]:
            r = random.Random(GRAINE+200+k)
            case = "Belvedere" if haut else "Grotte"
            sol = self.sol.altitude(*local(x0,z0))
            self.ajouter("porche",x0,z0,sol,6.2,6.3,5.5,pi if haut else 0,
                         r.getrandbits(30),0.,case)
            self.masques.append(arrondir(*local(x0,z0-3*k),9.,10.8,0))
            for j in range(n):
                b = pi*j/(n-1)
                x = x0+cos(b)*(15 if haut else 14)
                z = z0-k*((8 if haut else 9)*sin(b)+ (2.1 if haut else 3.2))
                w = r.uniform(3.6,6.) if haut else r.uniform(3.9,7.)
                y = min(sol-.84,self.sol.altitude(*local(x,z))-1.1)
                h = r.uniform(4.,7.)+5*sin(b) if haut else r.uniform(8.2,13.)+5.9*sin(b)
                self.ajouter("gris" if j%3 else "defile",x,z,y,w,w*r.uniform(.63,.93),
                             h,k*(.5-b),r.getrandbits(30),1.05,case)
            for s in (-1,1):
                for i in range(5 if haut else 9):
                    u = x0+s*(17+i*r.uniform(4.6,6.7))
                    v = z0-k*r.uniform(2,10)
                    self.paroi(r,"gris" if i%2 else "schiste",u,v,r.uniform(4,8),r.uniform(4,8),
                               r.uniform(2.,6.) if haut else r.uniform(9.,14.),r.uniform(-.3,.3))
            if haut:
                self.masques.append(arrondir(*local(x0+10,z0-12),8.2,6.,-.23))

    def vestiges(self):
        r = random.Random(GRAINE+324)
        x0,z0 = 2292,-1592
        for i,(x,z,a,l) in enumerate((
            (-60,-50,0,40),(-60,-50,pi/2,81),(40,-39,pi/2,50),(-40,51,0,100),
            (64,14,-.2,38),(-27,-27,0,42),(-24,-27,pi/2,38),(19,-63,0,54),(78,-63,pi/2,44))):
            for j,b in enumerate(np.arange(0,l,4.5)):
                s,t = pivoter(b,0,a)
                u,v = pivoter(x+s,z+t,-.28)
                u+=x0
                v+=z0
                if not self.routes.libre(u,v,3.3,3.3,a-.28,2.8):
                    continue
                if r.random()<.18:
                    self.paroi(r,"eboulis",u,v,1.92,1.35,r.uniform(.61,1.26),a-.66)
                    continue
                h = max(1.1,3.5+2.55*cos(i+j*.51)+r.uniform(-1.4,1.3))
                self.ajouter("bastion",u,v,self.sol.altitude(*local(u,v))-.56,2.23,2.38,h,
                             a-.28,r.getrandbits(30),1.31,"Ruines")
                if r.random()<.6:
                    p,q=pivoter(r.uniform(-1.,1.),r.uniform(3.6,5.9),a-.28)
                    self.paroi(r,"eboulis",u+p,v+q,r.uniform(.53,2.),r.uniform(.43,1.78),
                               r.uniform(.37,1.71),a-.28+r.uniform(-.67,.67))
        for i,h in enumerate([8.72,4.18,7.21,2.83,6.31,9.24,8.65]):
            x,z = pivoter(i*9-27,28,-.28)
            u,v = x0+x,z0+z
            if self.routes.libre(u,v,2.4,2.4,-.28):
                self.ajouter("colonne",u,v,self.sol.altitude(*local(u,v))-.19,2.24,2.24,h,
                             -.28,r.getrandbits(30),1.1,"Ruines")
        for cas,seuil in SEUILS.items():
            k=1 if cas=="Ruines" else -1
            u,v,sol=seuil.x,seuil.z,seuil.cote
            angle=seuil.angle-(pi if k<0 else 0)
            self.ajouter("arc" if k>0 else "haut",u,v,sol,10.,4.9,9.93,angle,
                         r.getrandbits(30),0.,cas)
            for i in [-1,0,1]:
                a,b = pivoter(7.7*i,-(2.8 if k>0 else 6.7)*k,angle)
                self.masques.append(arrondir(*local(u+a,v+b),5.2,7.2,angle))

    def versants(self):
        # Des affleurements roux sur les lacets de l'est, en grappes espacées.
        for j,(x,z,w,h) in enumerate([(1844,1171,204,120),(1622,1415,186,225),
                (1402,1054,128,64),(1221,535,113,162),(854,12,67,86),
                (926,-225,68,124),(1498,-1285,58,84)]):
            r = random.Random(GRAINE+451+j)
            for i in range(18):
                a = r.random()*tau
                d = r.uniform(.18,1.)
                u,v = x+cos(a)*d*w,z+sin(a)*d*h
                if self.sol.surface(*local(u,v))[3]>.35:
                    continue
                base = r.uniform(1.74,8.74)
                for k in range(r.randint(2,5)):
                    f = base*.74**k
                    self.paroi(r,"rouille",u+k*f*.92,v+f*sin(a)*k,f,f*r.uniform(.45,.87),
                               f*r.uniform(.48,1.47),a+.24*k)
        # Entaille sèche de Rēzeru. L'arche reste libre sur ses deux culées.
        r = random.Random(GRAINE+591)
        for k in [-1,1]:
            for j in range(-10,11):
                x,z = pivoter(k*(11.9+r.uniform(-1.3,2.7)),j*3.4,pi-.59)
                self.paroi(r,"ardoise",-4114+x,2755+z,r.uniform(2,5.),r.uniform(2,4.),
                           r.uniform(.54,2.6),pi*.5-.59,2.85)

    def ecrire(self,dossier):
        self.couronne()
        self.canyon()
        self.grottes()
        self.vestiges()
        self.versants()
        lots = {}
        # Les ardoises précèdent les maisons dans la fabrication historique.
        # Conserver leur réserve de semis même si la roche cède la place à
        # une marche, un bûcher ou un accès. Les autres tirages restent fixes.
        murs,acces=abords_rezeru()
        obstacles=murs+acces
        retraits=[]
        for i,(cle,liste) in enumerate(self.lots.items()):
            places=[]
            for piece in liste:
                genre,_,x,_,z,w,d,_,_=piece
                if genre=="ardoise" and not libre_bati(x,z,1.234*max(w,d)+.446,obstacles):
                    retraits.append(piece)
                    self.nombre[genre]-=1
                else:
                    places.append(piece)
            if not places:
                continue
            liste=places
            nom = cle if isinstance(cle,str) else f"Plaque_{i:03d}"
            x0 = min(p[2]-max(p[5:7]) for p in liste)
            z0 = min(p[4]-max(p[5:7]) for p in liste)
            x1 = max(p[2]+max(p[5:7]) for p in liste)
            z1 = max(p[4]+max(p[5:7]) for p in liste)
            cx,cz = .5*(x0+x1), .5*(z0+z1)
            banque = nom.lower() if isinstance(cle,str) else f"front{floor((cx+2500)/1280)}"
            lots[nom] = {"centre":arrondir(cx,cz),"rayon":round(.5*hypot(x1-x0,z1-z0)+6.,3),
                         "banque":banque,"pieces":liste}
        d = {"format":"aincrad.dalhari/1","graine":GRAINE,"effectifs":dict(self.nombre),
             "lots":lots,"exclusions":self.masques,"retraits_rezeru":retraits,
             "assises":{nom:seuil.assise(local) for nom,seuil in SEUILS.items()}}
        dossier.mkdir(exist_ok=True,parents=True)
        (dossier/"dalhari.json").write_text(json.dumps(d,ensure_ascii=False,separators=(",",":"))+"\n",
                                          encoding="utf-8",newline="\n")
        print(len(lots),"secteurs",sum(self.nombre.values()),"pièces",dict(self.nombre))


if __name__=="__main__":
    Bancs().ecrire(Path(sys.argv[1]) if len(sys.argv)>1 else MONDE)
