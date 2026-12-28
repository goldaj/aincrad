"""Blender 4.5 en arrière-plan. Ponts, anneaux, cordages et barques du plateau."""
from __future__ import annotations

import json
import math
from math import cos, sin, tau, pi
from pathlib import Path
import random
import sys

from mathutils import Vector as V

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from ensembles_blender import preparer, livrer, ROOT
from vasques_blender import corbeille
from greves_blender import abords_jetee, marais
from maillage import (BLOC, BOIS, CUIVRE, FER, GRÈS, LAITON, LAMPE, PLEIN, TRONC,
                       Lot, X, Y, Z, axial, melange, rotation)

FER_NOIR, OR, CORDE = "475054", "e1b368", "c6a06b"
CHENE, POUTRE, ARGILE = "b58152", "81583b", "90462e"
CREME, CRAIE, ANCIEN = "e8d8ae", "cabca7", "a19d87"
DEUX = (-1, 1)


def lerp(a,b,t):
    return a + (b-a)*t


def corde(o, a, b, courbure, r, teinte=CORDE, n=9):
    pts = [V(a).lerp(V(b),i/n)-Y*(4*courbure*i*(n-i)/n**2) for i in range(n+1)]
    o.courbe(pts,r,teinte,BOIS,6,lisser=True)


def fanal(o, point, t=1., dorure=True):
    p = V(point)
    def section(y, h, r, q, m, c):
        o.fut(p+Y*y*t,p+Y*(y+h)*t,r*t,q*t,c,m,6)
    section(0,.1,.132,.086,FER,FER_NOIR)
    section(.1,.05,.106,.19,LAITON,OR)
    section(.15,.295,.154,.185,LAMPE,"ffd29c")
    for j in range(6):
        a = tau*j/6
        d = (X*cos(a)+Z*sin(a))*t
        o.fut(p+d*.154+Y*.151*t,p+d*.186+Y*.445*t,.017*t,.014*t,FER_NOIR,FER,4)
    section(.445,.035,.224,.22,FER,FER_NOIR)
    section(.48,.16,.22,.036,CUIVRE,"5a978b" if dorure else "9e6143")
    section(.64,.082,.046,.006,LAITON,OR)


class Pont:
    """L'axe x du dessin est celui de la marche. La rive est à z constant."""
    def __init__(self, d, proche):
        self.d, self.detail = d, proche
        self.v, self.l, self.w = d["variante"], d["longueur"], d["largeur"]
        self.g = d["genre"]
        self.r = random.Random(2465+sum(map(ord,d["nom"])))
        self.y0 = d["profil"][0]
        self.o = Lot(d["nom"] if proche else "Loin_"+d["nom"], (d["x"],self.y0,d["z"]),
                     d["a"], self.g.capitalize() if proche else "Silhouettes")
        self.boiserie = {"suspendu": "995930", "treillis": ("905f41","a26e43","6e6660")[self.v%3],
                         "jardin":"457f76", "jetee":"844e31","amarre":"986b4c",
                         "pilotis": ("77634e","655952")[self.v%2]}.get(self.g, POUTRE)
        self.pierre = ANCIEN if self.g=="arche" else [CREME,"ddbb93","c0beaf","f0dcad"][self.v%4]
        self.acc = ("4e968f","936348","476077","ba864e","8a4538")[self.v%5]
        if self.g=="ville" and self.v==12:
            self.pierre,self.acc="bcad92","587269"
        self.pierre_ou_bois = self.g in ("ville","arche","jardin")

    def h(self, x):
        a=self.d["profil"]
        i=max(0.,min(len(a)-1.,(x/self.l+.5)*(len(a)-1)))
        k=min(len(a)-2,int(i))
        return lerp(a[k],a[k+1],i-k)-self.y0

    def p(self, x, y=0, z=0):
        return V((x,self.h(x)+y,z))

    def serie(self, pas, marge=0):
        n = math.ceil((self.l-marge*2)/pas)
        return [lerp(-self.l/2+marge,self.l/2-marge,i/n) for i in range(n+1)]

    def assise(self,a,b,y,ep,largeur,ton,mat,z=0):
        # Un cisaillement vertical suit la pente sans décaler la coupe
        # au bout de chaque tronçon. Les tranches contiguës restent jointes.
        p,q = self.p(a,y,z),self.p(b,y,z)
        taille = (b-a,ep,largeur)
        axes = (X+Y*((q.y-p.y)/(b-a)),Y,Z)
        if mat==BOIS and largeur>1:
            # Chanfreiner les deux rives, sans fendre le plancher aux joints.
            self.o.taille_douce((p+q)*.5,taille,ton,mat,axes,0,.017)
        else:
            self.o.bloc((p+q)*.5,taille,ton,mat,axes)

    def traverses(self):
        o, w, pierre, r, g = self.o,self.w,self.pierre_ou_bois,self.r,self.g
        lame = self.assise
        # Profil continu sous les joints. Les lames restent distinctes de près.
        sol = self.serie(2 if self.detail else 5.5)
        if g=="jetee":
            n=len(self.d["profil"])-1
            sol=[self.l*(i/n-.5) for i in range(n+1)]
        for a,b in zip(sol,sol[1:]):
            if pierre:
                lame(a,b,-.254,.488,w,"ab9981" if g=="arche" else self.pierre,BLOC)
                if g=="ville" and self.v!=12:
                    # Le grès au-dessus des voussoirs reprend le pavage de
                    # l'avenue. Garder les mètres continus sur les deux UV.
                    bord = (w-.13)*.5
                    dalle = [(a,-bord),(a,bord),(b,bord),(b,-bord)]
                    o.decal = (0.,0.)
                    o.face([self.p(x,-.0025,z) for x,z in dalle],
                           ("ebdfcf","f0e2d6","d9d8d1","f1d9bf")[self.v%4],
                           GRÈS,uv=dalle,vent=18.+self.v/16.)
                else:
                    lame(a,b,-.038,.071,w-.13,melange(self.pierre,.85),GRÈS)
                for k in DEUX:
                    lame(a,b,-.31,.132,.168,self.acc if g!="arche" else "75705f",GRÈS,k*(w/2))
            else:
                lame(a,b,-.117,.17,w-.085,"654936" if self.detail else "a17854",BOIS)
                for z in (-w*.375,0,w*.375):
                    lame(a,b,-.28,.27,.25,self.boiserie,BOIS,z)
        if not self.detail:
            return
        if not pierre:
            pas = dict(suspendu=.252,treillis=.306,jetee=.29,amarre=.235,pilotis=.309)[g]
            pts = self.serie(pas)
            patine = {"treillis":"af8361","suspendu":"be8d5c","pilotis":"ab9070",
                      "jetee":"b08456","amarre":"ba9068"}[g]
            for i,(a,b) in enumerate(zip(pts,pts[1:])):
                x=(a+b)*.5
                l = w+r.uniform(-.041,.033)
                axes = axial(self.p(b)-self.p(a))
                ton = melange(patine, r.uniform(.71,1.161))
                o.taille_douce(self.p(x,-.063,r.uniform(-.041,.041)),
                               (b-a-.013,.125+r.uniform(-.005,.009),l),ton,BOIS,axes,2,.014)
                for k in DEUX:
                    v=self.p(x+r.uniform(-.034,.034),.003,k*w*.376)
                    o.fut(v-Y*.012,v+Y*.003,.019,.016,FER_NOIR,FER,6)
                if i%7==3:
                    pos=self.p(x,.001,r.uniform(-w*.26,w*.26))
                    o.fut(pos-Y*.004,pos+Y*.002,.033,.026,"724e31",BOIS,8)
            return
        if g=="ville":
            # Deux bandes de parement, filigrane de bronze et files de bornes.
            for a,b in zip(sol,sol[1:]):
                for k in DEUX:
                    for z,t,mat,ton in [(.37,.69,GRÈS,CREME),(1.2,.96,GRÈS,"d8c8ae"),
                                        (2.03,.47,GRÈS,self.acc),(2.34,.073,LAITON,OR)]:
                        lame(a,b,.002,.013,t,ton,mat,(w/2-z)*k)
            return
        pts = self.serie(.91 if g=="jardin" else .62)
        n = 3 if g=="jardin" else 5
        for i,(a,b) in enumerate(zip(pts,pts[1:])):
            for j in range(n):
                x=(a+b)/2
                z=(j+.5-n*.5)*w/n
                abime = g=="arche" and r.random()<.19
                if abime and j in [0,n-1]:
                    continue
                axes=axial(self.p(b)-self.p(a))
                o.taille_douce(self.p(x,r.uniform(-.041,-.037),z),(b-a-.014,.089,w/n-.018),
                               melange(self.pierre,r.uniform(.79,1.14)),GRÈS,axes,2,.011)
                if abime:
                    fente=((-.24,.1),(.088,.041),(.201,-.23),(.08,.031))
                    o.face([self.p(x+dx,.009,z+dz) for dx,dz in fente],"655c4f",PLEIN)

    def arches(self):
        o, w, l = self.o,self.w,self.l
        ruine = self.g=="arche"
        voute = self.d.get("voute",{})
        n = 1 if ruine else (3 if self.v%3!=1 else 5)
        milieu = voute["axe"] if ruine else min(29.5,l*.385)
        portee = milieu*2/n
        sous_oeuvre = voute["bas"] if ruine else (-2.77 if self.v==12 else -3.72)
        ton = "908b7e" if ruine else ("ad9c84" if self.v==12 else "d3c7b2")
        for k in DEUX:
            # Chaque culée rejoint la berge sous le tablier, y compris
            # sur les longs ponts bombés de la Cité.
            a,b = sorted((k*(milieu-.085), k*(l/2+.085)))
            tranches = math.ceil((b-a)/8.)
            for j in range(tranches):
                self.assise(lerp(a,b,j/tranches),lerp(a,b,(j+1)/tranches),
                            -2.36,3.98,w-.18,ton,BLOC)
        for i in range(n):
            x0=-milieu+i*portee
            xm=x0+portee/2
            # Les faces d'intrados et les tympans sont cousus anneau par anneau.
            def chant(t,an=0):
                return self.p(xm-math.cos(t)*(portee/2-voute.get("retrait",.38)+an),
                              sous_oeuvre+math.sin(t)*(voute.get("clef",-.71)-sous_oeuvre+an))
            nblocs = voute.get("blocs",19) if self.detail else 9
            for j in range(nblocs):
                a, b = pi*j/nblocs, pi*(j+1)/nblocs
                p, q=chant(a), chant(b)
                s,u=self.p(p.x,-.415),self.p(q.x,-.415)
                z=Z*(w/2-voute.get("rive",.103))
                o.face([p-z,q-z,q+z,p+z],"8e8576",BLOC)
                for k in DEUX:
                    v=k*z
                    o.face([p+v,s+v,u+v,q+v],ton,BLOC)
                    if not self.detail:continue
                    cle=j==nblocs//2
                    h=.64 if cle else self.r.uniform(.344,.466)
                    bas=[chant(a+.001),chant(b-.001),chant(b-.001,h),chant(a+.001,h)]
                    lev=Z*k*(.19 if cle else self.r.uniform(.088,.143))
                    if ruine and j in [3,14] and k>0:lev*=.38
                    plac=[point+v+lev for point in bas]
                    o.face(plac,melange(self.pierre,self.r.uniform(.68,1.19)),GRÈS)
                    for j0,j1 in ((0,1),(1,2),(2,3),(3,0)):
                        o.face([plac[j0],plac[j1],bas[j1]+v,bas[j0]+v],ton,GRÈS)
            if i>0:
                x=x0
                o.bloc(self.p(x,-3.18),(1.72,5.51,w+.8),ton,BLOC)
                for k in DEUX:
                    p=self.p(x,0,k*(w/2+.24))
                    o.fut(p-Y*6,p-Y*.54,1.42,.97,ton,BLOC,8)
                    o.fut(p-Y*.91,p-Y*.724,1.14,1.23,self.pierre,GRÈS,8)
                    o.fut(p-Y*.724,p-Y*.349,1.23,.264,self.acc,GRÈS,8)
        # Ressaut des culées. Le garde-corps s'interrompt avant le parvis du bord.
        for k in DEUX:
            for a in DEUX:
                x=a*milieu
                o.bloc(self.p(x,-2.78,k*(w/2-.19)),(1.05,4.87,.97),ton,BLOC)

    def parapet(self):
        o, w, g = self.o,self.w,self.g
        ruine = g=="arche"
        pts = self.serie(1.72 if ruine else 4.26,.53)
        for k in DEUX:
            z=k*(w/2-.184)
            for i,(a,b) in enumerate(zip(pts,pts[1:])):
                cassure=ruine and (i+3*k)%7 in [1,2]
                haut=.42 if cassure else (.77 if ruine else .97)
                if ruine:
                    o.poutre(self.p(a,.5*haut-.062,z),self.p(b,.5*haut-.062,z),
                             haut+.13,melange(ANCIEN,self.r.uniform(.65,1.)),BLOC,.38)
                else:
                    o.poutre(self.p(a,.264,z),self.p(b,.264,z),.58,self.pierre,BLOC,.45)
                if not cassure:
                    o.poutre(self.p(a,haut,z),self.p(b,haut,z),.165,CREME if not ruine else ANCIEN,GRÈS,.414)
                if not self.detail or ruine: continue
                m=7 if self.v%3==0 else 6
                for j in range(m):
                    x=lerp(a,b,(j+.5)/m)
                    p=self.p(x,.55,z)
                    o.fut(p,p+Y*.366,.119,.084,CREME,GRÈS,6)
                    o.fut(p+Y*.117,p+Y*.183,.124,.121,self.acc,GRÈS,6)
                o.poutre(self.p(a,.449,z),self.p(b,.449,z),.069,self.acc,GRÈS,.466)
            for i,x in enumerate(pts):
                if ruine and i%3==1:continue
                h = .905 if ruine else 1.15
                p=self.p(x,0,z)
                o.bloc(p+Y*(h*.5),(.48,h,.56),self.pierre,GRÈS)
                o.bloc(p+Y*h,(.583,.119,.614),self.acc if not ruine else "918970",GRÈS)
                if not ruine:
                    if i%4==0 or i==len(pts)-1:
                        o.fut(p+Y*1.2,p+Y*3.47,.128,.071,FER_NOIR,FER,8)
                        if self.d["nom"]=="Boulevard07":
                            corbeille(o,p,k,i,self.detail)
                        if not self.detail:
                            o.fut(p+Y*3.46,p+Y*4.204,.145,.27,"ffd29c",LAMPE,5)
                            o.fut(p+Y*4.204,p+Y*4.638,.344,.028,"5a978b",CUIVRE,5)
                            continue
                        o.fut(p+Y*1.23,p+Y*1.61,.224,.165,self.acc,GRÈS,8)
                        o.fut(p+Y*3.33,p+Y*3.5,.095,.173,OR,LAITON,8)
                        fanal(o,p+Y*3.5,1.61)
                    elif self.detail and i%2==1:
                        o.fut(p+Y*1.2,p+Y*1.47,.237,.035,CREME,GRÈS,4,angle=pi/4)

    def suspension(self):
        o, w, l = self.o,self.w,self.l
        t=l/2-3.1
        for a in DEUX:
            for k in DEUX:
                z=(w/2-.17)*k
                p=self.p(a*t,0,z)
                o.bloc(p+Y*1.97,(.48,6.45,.49),self.boiserie,BOIS)
                o.bloc(p-Y*.54,(.93,2.38,.88),"b3a998",BLOC)
                o.poutre(p+Y*3.1,self.p(a*(l/2-.88),.18,z),.21,CHENE)
                if self.detail:
                    for h in [.613,.73,3.95,4.61]:
                        o.bloc(p+Y*h,(.525,.124,.545),FER_NOIR,FER)
                    o.fut(p+Y*5.19,p+Y*5.61,.488,.118,"55857e",CUIVRE,4,angle=pi/4)
                    fanal(o,p+Y*.87+X*a*.43,1.08)
                    o.poutre(p+Y*.87,p+Y*.87+X*a*.493,.13,FER_NOIR,FER)
            o.bloc(self.p(a*t,4.05),(1.02,.29,w+.997),POUTRE,BOIS)
            for k in DEUX:
                o.poutre(self.p(a*t,2.79,k*(w/2-.16)),self.p(a*t,4.037,k*.89),.183,CHENE)
        for k in DEUX:
            z=(w/2-.17)*k
            a,b=self.p(-t,4.83,z),self.p(t,4.83,z)
            corde(o,a,b,3.75,.109,CORDE,40)
            for j in range(1,24):
                u=j/24
                x=-t+u*2*t
                v=a.lerp(b,u)-Y*(15*u*(1-u))
                o.fut(self.p(x,-.33,z),v,.039,.037,CORDE,BOIS,6)
                if self.detail:
                    for i in range(3):
                        p=v+X*(i-1)*.067
                        o.fut(p-X*.031,p+X*.031,.143,.143,"846039",BOIS,8)
                    # Les deux suspentes portent la même traverse sous le tablier.
                    if k==1:
                        o.bloc(self.p(x,-.27),(.153,.174,w+.63),self.boiserie,BOIS)
            for a in DEUX:
                corde(o,self.p(t*a,4.85,z),self.p(l/2*a,.15,z),.029,.123)

    def arabesque(self,a,b,z,indice):
        # Courbes de ferronnerie autour des trois îlots. Les deux volutes
        # reprennent le pétale de la corolle qui flotte sous la passerelle.
        o=self.o
        centre=(a+b)*.5
        ecart=(b-a)*.5
        laque=["307572","366c72","49765a"][self.v%3]
        for k in DEUX:
            courbe=[]
            for j in range(13):
                t=j/12.
                ang=2.24*pi*t-.53*pi
                rayon=1.-.868*t
                x=centre+k*ecart*(.403+.504*rayon*cos(ang))
                y=.561-.301*rayon*sin(ang)
                courbe.append(self.p(x,y,z))
            o.courbe(courbe,.031,laque,CUIVRE,5,lisser=True)
            q=courbe[-1]
            o.boule(q,(.058,.058,.058),OR,LAITON,6,3)
            x=a+(b-a)*(.5+.401*k)
            o.poutre(self.p(x,.216,z),self.p(x,.958,z),.05,laque,CUIVRE,.068)
        p=self.p(centre,.563,z)
        if indice%3==1:
            for k in DEUX:
                o.poutre(p,p+Y*(.37*k),.036,laque,CUIVRE)
            o.boule(p,(.179,.197,.056),laque,CUIVRE,10,5)
            o.boule(p,(.117,.151,.081),OR,LAITON,8,4)
        else:
            for k in DEUX:
                o.poutre(p+X*(k*.269),p+Y*.341,.047,laque,CUIVRE)
                o.poutre(p+X*(k*.269),p-Y*.327,.047,laque,CUIVRE)
            o.boule(p,(.074,.146,.057),OR,LAITON,6,4)

    def portique_fluvial(self,a,b,z,i):
        # Une main courante délavée et deux cordages sur les Chenaux.
        # Les montants gardent leurs colliers de cuivre hors du passage.
        o=self.o
        corde(o,self.p(a,.687,z),self.p(b,.687,z),.061+.015*(i%3),.038,"c2a073")
        corde(o,self.p(a,.416,z),self.p(b,.416,z),.083,.024,"dabf8d")
        for t in (.23,.77):
            x=lerp(a,b,t)
            o.poutre(self.p(x,.212,z),self.p(x,.961,z),.081,"416774",BOIS)
            for h in (.28,.872):
                o.bloc(self.p(x,h,z),(.096,.062,.1),"9c7355",CUIVRE)
        for t in (.299,.467,.638):
            o.fut(self.p(a,t,z),self.p(a,t+.061,z),.13,.13,"ad8358",BOIS,8)

    def pilotis(self):
        o, w, l, g = self.o,self.w,self.l,self.g
        barque = g in ("jetee","amarre")
        if g=="suspendu":
            self.suspension()
        else:
            pas = dict(jardin=7.6,treillis=10.4,jetee=5.8,amarre=4.,pilotis=5.46)[g]
            pts = self.serie(pas,.38)
            for x in pts:
                z=w/2-.256
                if g=="jardin":
                    o.bloc(self.p(x,-1.85),(1.14,3.1,w+.24),self.pierre,BLOC)
                    o.bloc(self.p(x,-.506),(1.51,.224,w+.534),"79a7a4",GRÈS)
                    continue
                o.bloc(self.p(x,-.394),(.34,.32,w+.285),self.boiserie,BOIS)
                for k in DEUX:
                    if barque and [round(x,4),round(z*k,4)] not in self.d["pilotis"]:
                        continue
                    p=self.p(x,0,z*k)
                    profondeur = 6.4 if g=="treillis" else 3.97
                    o.fut(p-Y*profondeur,p+Y*(.403 if barque else .07),.193,.173,self.boiserie,TRONC,8)
                    if g=="treillis":
                        o.fut(p-Y*profondeur,p-Y*.81,.711,.501,"a6a091",BLOC,6)
                        for a in DEUX:
                            if -l/2 < x+a*3.7 < l/2:
                                o.poutre(p-Y*2.114,self.p(x+a*3.7,-.29,k*z),.243,self.boiserie)
                    if barque and self.detail:
                        o.fut(p+Y*.36,p+Y*.447,.183,.182,FER_NOIR,FER,8)
                        for i in range(3):
                            o.fut(p+Y*(.232-.044*i),p+Y*(.275-.044*i),.198,.194,CORDE,BOIS,9)
            if barque:
                if self.detail and g=="jetee":
                    self.barques()
                    self.filets()
                return
        pts=self.serie(2.42 if g=="pilotis" else 3.46,.337)
        for k in DEUX:
            z=k*(w/2-.16)
            for i,x in enumerate(pts):
                p=self.p(x,0,z)
                haut=1.13 if g!="pilotis" else self.r.uniform(.8,1.08)
                if g=="suspendu" and abs(abs(x)-(l/2-3.1))<.45:
                    continue
                if g=="pilotis":
                    o.fut(p-Y*.482,p+Y*haut,.106,.084,self.boiserie,TRONC,7)
                else:
                    o.bloc(p+Y*.422,(.167,1.39,.167),self.boiserie,BOIS)
                if self.detail:
                    o.fut(p+Y*(haut-.1),p+Y*haut,.132,.122,FER_NOIR if g!="jardin" else OR,FER,6)
                    if g in ("jardin","treillis") and (i==0 or i==len(pts)-1 or i%6==0):
                        if g=="treillis" and self.v==1:
                            o.fut(p+Y*haut,p+Y*(haut+.322),.083,.071,"557785",CUIVRE,7)
                            fanal(o,p+Y*(haut+.322),.96,False)
                        elif g=="jardin":
                            o.fut(p+Y*haut,p+Y*(haut+.169),.157,.081,OR,LAITON,8)
                            o.boule(p+Y*(haut+.283),(.173,.238,.173),"fff0ba",LAMPE,9,6)
                            o.fut(p+Y*(haut+.488),p+Y*(haut+.614),.094,.012,OR,LAITON,7)
                        else:
                            fanal(o,p+Y*haut,1.21)
                    if g=="pilotis":
                        for j in range(3):
                            q=p+Y*(.754+j*.033)
                            o.fut(q,q+Y*.034,.111,.111,"b39267",BOIS,8)
            for i,(a,b) in enumerate(zip(pts,pts[1:])):
                if g in ("pilotis","suspendu"):
                    corde(o,self.p(a,.79,z),self.p(b,.79,z),.088 if g=="suspendu" else .171,.044,n=7)
                    if self.detail:
                        corde(o,self.p(a,.343,z),self.p(b,.343,z),.095,.025,n=5)
                else:
                    teinte="416774" if g=="treillis" and self.v==1 else self.boiserie
                    o.poutre(self.p(a,.956,z),self.p(b,.956,z),.127,teinte,BOIS,.18)
                    if self.detail:
                        o.poutre(self.p(a,.214,z),self.p(b,.214,z),.113,CHENE if g!="jardin" else CREME)
                        if g=="jardin":
                            self.arabesque(a,b,z,i)
                            continue
                        if g=="treillis" and self.v==1:
                            self.portique_fluvial(a,b,z,i)
                            continue
                        for j in DEUX:
                            if g=="treillis" and self.v==2 and j==1:
                                continue
                            o.poutre(self.p(a,.565-j*.334,z+j*.034),
                                     self.p(b,.565+j*.334,z+j*.034),.079,self.boiserie)

    def filets(self):
        # Une nappe de cordage en train de sécher. Le fil, les attaches et
        # les flotteurs restent en volume quand on arrive par le côté.
        o = self.o
        x1, x2, z = (3.15, 8.19, 1.26) if not self.v else (-15.63,-10.9,2.41)
        pts=[]
        for i,x in enumerate((x1,x2)):
            p=self.p(x,0,z)
            h=2.77 if i==0 else 2.162
            o.fut(p-Y*.61,p+Y*h,.107,.081,self.boiserie,TRONC,8)
            for k in range(5):
                o.fut(p+Y*(h-.458+k*.047),p+Y*(h-.414+k*.047),.111,.11,CORDE,BOIS,8)
            pts.append(p+Y*(h-.264))
        def filet(a,b):
            p=pts[0].lerp(pts[1],a)
            return p-Y*(b*(1.269+.36*sin(a*4.8))+.44*sin(a*pi))+Z*(.141*b*sin(13*a)+.17*b*b)
        for i in range(32):
            a=i/31
            if i%3==0:
                q=filet(a,0)
                o.fut(q-X*.051,q+X*.051,.076,.071,"df7440" if i%2 else "efdaa2",GRÈS,7)
            o.courbe([filet(a,j/10) for j in range(11)],.014 if i in (0,31) else .0067,"968365",BOIS,4)
        for i in range(11):
            o.courbe([filet(j/31,i/10) for j in range(32)],.019 if i==0 else .0068,"957346",BOIS,4)
        if self.v:
            fanal(o,self.p(x1,2.77,z),1.2)
            for x,z in [(13.51,2.42),(21.62,-2.445)]:
                p=self.p(x,0,z)
                o.fut(p,p+Y*2.15,.122,.082,"825334",BOIS,8)
                for k in range(3):
                    o.fut(p+Y*(1.69+k*.099),p+Y*(1.726+k*.099),.106,.108,FER_NOIR,FER,8)
                fanal(o,p+Y*2.15,1.56)
        # Glènes en spirale et deux casiers de vannerie. Les glènes sont assez
        # basses pour y poser le pied. Les casiers ont leurs appuis propres.
        for x,z in ([(8.94,.869),(-5.325,-.914)] if not self.v else [(-13.1,1.68),(-1.,-1.82),(6.85,-1.92),(11.,1.891)]):
            def spire(a):
                s=(.108+.166*a)
                return self.p(x+s*cos(tau*4*a),.031+.037*a,z+s*sin(tau*4*a))
            o.courbe([spire(j/76) for j in range(77)],.024,CORDE,BOIS,5,lisser=True)
            corde(o,spire(1),self.p(x+.93,.033,z+.014),.018,.023)
        for x,z in ([(-4.123,-1.05)] if not self.v else [(-6.07,1.65),(-5.32,1.596),(13.14,-1.68)]):
            p=self.p(x,.325,z)
            for j in range(12):
                a=tau*j/12
                u=.293*(X*cos(a)+Y*sin(a))
                o.poutre(p+u-Z*.437,p+u+Z*.437,.042,"ac7a4c")
            for j in range(13):
                q=p+Z*(j*.069-.414)
                o.courbe([q+.315*V((cos(tau*k/12),sin(tau*k/12),0.)) for k in range(13)],
                         .029 if j in [0,6,12] else .016,"b48c59",BOIS,5)
            for k in DEUX:
                o.fut(p+Z*(k*.291),p+Z*(k*.436),.154,.286,"856339",BOIS,12,False)
            corde(o,p+Y*.29-Z*.28,p+Y*.29+Z*.28,-.132,.026,"906734")

    def barques(self):
        o=self.o
        # Le lot est centré à la cote de la première lame, les coques et
        # les amarres extérieures restent à la cote du dernier tronçon.
        fond=self.h(self.l*.5)
        flotte = [(3.,-2.85,.022,2.18,"4b847a")]
        if self.v==1:
            flotte = [(-12.15,-7.,-1.566,2.41,"416681"),(8.,7.,1.62,2.9,"a8482f"),
                      (14.33,-12.,1.58,2.13,"4a7b61"),(18.14,4.76,.085,2.22,"598389") ]
        for j,(x,z,a,l,laque) in enumerate(flotte):
            u,v,t=rotation(a)
            def p(q,y,h):
                return V((x,fond-.53,z))+u*(q*l)+v*y+t*h
            def bord(q):
                return .077+(1.-q*q)**.67*.815
            for k in DEUX:
                for i in range(-9,9):
                    a0,b0=i/9,(i+1)/9
                    def f(q,etage):
                        largeur = bord(q)
                        return p(q,(-.23,-.064,.153,.326,.403)[etage]+.22*q*q,
                                 k*largeur*(.23,.63,.94,1.,1.)[etage])
                    for r in range(4):
                        o.face([f(a0,r),f(b0,r),f(b0,r+1),f(a0,r+1)],
                               ("573e2f","80573c",laque,"e7dfb4")[r],BOIS)
                    o.poutre(f(a0,4),f(b0,4),.072,POUTRE)
                    if i%3==0:
                        o.courbe([f(a0,r) for r in range(5)],.039,CHENE,BOIS,5)
            for q in (-.43,0,.43):
                # La coque se resserre vers la proue et la poupe. Suivre la
                # courbe sur les deux chants et poser les bancs sur deux pieds.
                coins=[]
                for x0,k in ((q-.161/l,-1),(q+.161/l,-1),(q+.161/l,1),(q-.161/l,1)):
                    coins.append(p(x0,.335,k*bord(x0)*.943))
                o.face(list(reversed(coins)),CHENE,BOIS)
                o.face([c-Y*.082 for c in coins],POUTRE,BOIS)
                for a0,b0 in zip(coins,coins[1:]+coins[:1]):
                    o.face([a0,b0,b0-Y*.082,a0-Y*.082],CHENE,BOIS)
                for k in DEUX:
                    ecart=k*.563*bord(q)
                    o.poutre(p(q,.083+.22*q*q,ecart),p(q,.26,ecart),.071,POUTRE,BOIS,.208)
            # Un plancher joint dissimule la ligne d'eau à l'intérieur.
            for i in range(-9,9):
                a0,b0=i/9,(i+1)/9
                o.face([p(q,.088+.22*q*q,m*bord(q)*.837) for q,m in ((a0,-1),(a0,1),(b0,1),(b0,-1))],
                       "926034",BOIS)
            for k in DEUX:
                o.poutre(p(k,-.028,0),p(k,.728,0),.166,"80553b",BOIS)
            o.poutre(p(-.71,.345,.034),p(.48,.425,.508),.062,POUTRE)
            o.poutre(p(.43,.425,.493),p(.746,.44,.628),.053,CHENE,BOIS,.159)
            if self.v==0:
                corde(o,p(-1,.667,0),self.p(0,.27,-1.23),.275,.024)
            else:
                q = p(1,.667,0) if j==3 else p(-1,.667,0)
                g = V([(-8.944,.281,-3.06),(5.944,.281,3.06),(18.056,.281,-10.756),(21.62,.281,2.444)][j])
                corde(o,q,g+Y*fond,.107,.026)

    def nympheas(self):
        # UV2.y = 12 sur les seuls verts flottants. Leur matière reçoit la
        # même onde que la nappe et reste lisible sur sa face inférieure.
        o = self.o
        r = random.Random(33027+sum(map(ord,self.d["nom"])))
        def radial(a):
            return X*cos(a)+Z*sin(a)
        def voile(pts, couleurs):
            o.face(pts, couleurs[0], PLEIN, tons=couleurs, vent=12.)
        tons = [("a32d51","ffd6eb"),("ffe1a0","fffef5"),("c05484","ffe9e7"),
                ("dc7919","ffef70"),("dad79a","fffde4")]
        for u,v,h,rayon,floraison in self.d["flotteurs"]:
            p=V((u,h-self.y0+.009,v))
            debut=r.uniform(0,tau)
            tour=tau-r.uniform(.177,.409)
            vert=r.choice(("5c9542","86a447","567d3c","638e34","43764e","699448"))
            clair=melange(vert,r.uniform(1.09,1.34))
            fonce=melange(vert,.63)
            centre=p+radial(debut)*rayon*.083
            arc=[]
            for j in range(17):
                a=debut+tour*j/16
                tangente=radial(a)
                bord=p+tangente*rayon*(.97+.052*sin(5*a+debut))
                bord+=Y*rayon*(.044+.087*abs(sin(a+.38))**5)
                arc.append(bord)
            for j,(a,b) in enumerate(zip(arc,arc[1:])):
                point=clair if j%3==0 else vert
                voile([centre,b,a],[fonce,point,vert])
                voile([a,b,b-Y*.009,a-Y*.009],[vert,vert,fonce,fonce])
                if j%3==0:
                    voile([centre+Y*.001,centre.lerp(b,.072)+Y*.002,
                           centre.lerp(a,.871)+Y*.002],[vert,clair,clair])
            if floraison<0:
                continue
            base,bout=tons[floraison]
            f=centre+Y*.026
            amplitude=.34 if floraison==3 else .61
            taille=amplitude*max(.18,rayon)
            for couche in (0,1):
                n=8 if couche==0 else 6
                for j in range(n):
                    a=debut+(j+couche*.45)*tau/n
                    axe=radial(a)
                    flanc=radial(a+pi*.5)
                    t=taille*r.uniform(.889,1.084)
                    m=f+(axe*(.71-.27*couche)+Y*(.174+.23*couche))*t
                    c=f+(axe*(1.-.387*couche)+Y*(.54+.369*couche))*t
                    relief=m-Y*(.119*t)
                    droite=m+flanc*(.274*t)
                    gauche=m-flanc*(.274*t)
                    voile([f,droite,c,relief],[base,bout,bout,base])
                    voile([f,relief,c,gauche],[base,base,bout,bout])
            for j in range(8):
                a=debut+j*tau/8
                b=debut+(j+1)*tau/8
                sommet=f+Y*(taille*.642)
                voile([sommet,f+radial(b)*(.29*taille),f+radial(a)*(.29*taille)],
                      ["fff386","e07824","efb532"])

    def descente(self):
        o=self.o
        r=random.Random(3017)
        # Trois volées coupées par les vestiges du pavage. Les cassures
        # restent à moins d'un centimètre du plan de marche au centre.
        for i,(pied,pas,w,haut) in enumerate(self.d["marches"]):
            y=haut-self.y0
            x=pied+.5*pas
            if not self.detail:
                o.bloc(V((x,y-.134,0)),(pas,.268,w),"a9927d",GRÈS)
                continue
            o.bloc(V((x,y-.151,0)),(pas-.02,.222,w-.148),"63544a",GRÈS)
            bandes=[-w*.5,r.uniform(-1.04,-.538),r.uniform(-.347,.25),r.uniform(.617,1.278),w*.5]
            for j,(a,b) in enumerate(zip(bandes,bandes[1:])):
                coin=(i+j*7)%11 in (2,4,9) and j in (0,3)
                fente=r.uniform(.071,.23) if coin else r.uniform(.008,.015)
                ton=r.choice(("ad9983","b2a495","a49179","ab9e8d","867465","c0ae97"))
                centre=V((x-fente*.5,y-.1-r.uniform(.0,.006),(a+b)*.5))
                o.taille_douce(centre,(pas-fente,.2,b-a-.009),ton,GRÈS,k=2,coupe=.029 if coin else .017)
                if coin:
                    p=centre+X*(pas-fente)*.5
                    o.bloc(p+X*fente*.443+Y*.018,(fente*.802,.121,b-a-.074),melange(ton,.659),GRÈS)
                    for _ in range(3):
                        e=r.uniform(.027,.073)
                        q=p+X*(fente+.065)+Z*r.uniform(-.19,.19)-Y*.011
                        o.boule(q,(e,e*.637,e*.871),melange(ton,r.uniform(.79,1.1)),GRÈS,5,3)
            for k in DEUX:
                if r.random()<.232:
                    continue
                p=V((x,y-.103,k*(w*.5+.186)))
                o.taille_douce(p,(pas-.04,r.uniform(.208,.301),.32),"8b7967",GRÈS,k=0,coupe=.028)

    def generer(self, mats):
        self.traverses()
        if self.g in ("ville","arche"):
            self.arches()
            self.parapet()
        else:
            self.pilotis()
        if self.detail and self.d.get("flotteurs"):
            self.nympheas()
        if self.detail and self.g=="jetee":
            abords_jetee(self.o,self.d)
        if self.detail and self.g=="pilotis":
            marais(self.o,self.d)
        if self.d.get("marches"):
            self.descente()
        return self.o.finir(mats)


def banque(d):
    if d["genre"]=="ville":
        return f"pierre_{d['variante']//3}"
    if d["genre"] in {"jetee","amarre"}: return "amarrages"
    return d["genre"]


def produire():
    profil=json.loads((ROOT/"jeu/monde/ouvrages.json").read_text(encoding="utf-8"))
    mats=preparer()
    lots={}
    for d in profil["tabliers"]:
        for proche in (True,False):
            obj=Pont(d,proche).generer(mats)
            lots.setdefault(banque(d) if proche else "silhouettes",[]).append(obj)
    livrer("Ouvrages","ouvrages",lots,lots["suspendu"][0].location)


if __name__=="__main__":
    produire()
