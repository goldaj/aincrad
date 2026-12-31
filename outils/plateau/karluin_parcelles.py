"""Réserves de passage et petites emprises de volumes, en mètres est/sud.

Classe utilisable dans Blender ou sans Blender. Le test porte sur les quatre
normales des rectangles orientés. L'index de voisinage ne décide rien seul.
"""
from collections import defaultdict
from math import atan2, cos, sin, hypot


class Emprise:
    __slots__=("x","z","a","b","u","v","rayon","usage")

    def __init__(self,x,z,l,e,angle=0.,usage=""):
        self.x=x
        self.z=z
        self.a=l*.5
        self.b=e*.5
        self.u=(cos(angle),sin(angle))
        self.v=(-self.u[1],self.u[0])
        self.rayon=hypot(self.a,self.b)
        self.usage=usage

    def touche(self,q,marge):
        dx,dz=q.x-self.x,q.z-self.z
        if dx*dx+dz*dz>(self.rayon+q.rayon+marge)**2: return False
        for axe in (self.u,self.v,q.u,q.v):
            x,z=axe
            d=abs(x*dx+z*dz)
            a=self.a*abs(x*self.u[0]+z*self.u[1])+self.b*abs(x*self.v[0]+z*self.v[1])
            b=q.a*abs(x*q.u[0]+z*q.u[1])+q.b*abs(x*q.v[0]+z*q.v[1])
            if d>=a+b+marge: return False
        return True


class Sol:
    def __init__(self,pas=23.):
        self.pas=pas
        self.cases=defaultdict(list)

    def cases_de(self,q,marge=0.):
        x,z=q.x,q.z
        r=q.rayon+marge
        for i in range(int((x-r)//self.pas),int((x+r)//self.pas)+1):
            for j in range(int((z-r)//self.pas),int((z+r)//self.pas)+1):
                yield (i,j)

    def reserver(self,q):
        for case in self.cases_de(q): self.cases[case].append(q)

    def disponible(self,q,marge=.0):
        for case in self.cases_de(q,marge):
            for v in self.cases.get(case,()):
                if q.touche(v,marge): return False
        return True

    def prendre(self,q,marge=.0):
        if not self.disponible(q,marge): return False
        self.reserver(q)
        return True

    def rue(self,trajet,largeur,usage="rue"):
        for (x,z),(u,v) in zip(trajet,trajet[1:]):
            l=hypot(u-x,v-z)
            if l<.001: continue
            n=max(1,int(l/self.pas+.999))
            for i in range(n):
                b=(i+.5)/n
                self.reserver(Emprise(x+(u-x)*b,z+(v-z)*b,l/n+largeur,largeur,atan2(v-z,u-x),usage))


# Les grands ouvrages ont un chantier qui leur est propre. Les réservations
# peuvent toucher des maisons du registre, le contrôle se fait sur les volumes.
CARRES=[
    (640.,3730.,119.,112.),(768.,3741.,128.,89.),(560.,3423.,61.,76.),
    (360.,3541.,79.,68.),(334.,3800.,102.,38.),(392.,3801.,87.,16.),
    (560.,4090.,58.,40.),(640.,3378.,55.,43.),(982.,3720.,61.,62.),
    (290.,3730.,65.,45.),(624.,3861.,41.,54.),
]


def plan_rues(plan):
    s=Sol()
    for x,z,w,e in CARRES: s.reserver(Emprise(x,z,w,e,0.,"ouvrage"))
    for i,voie in enumerate(plan["voies"]):
        if i not in (0,1,4,5): continue
        passage=[q for q in voie if 210.<q[0]<1070. and 3300.<q[1]<4160.]
        s.rue(passage,plan["largeurs"][i]+1.3)
    for i,t in enumerate(plan["annexes"][:31]): s.rue(t,8.7 if i in (15,16) else 4.12)
    return s


def plan_ville(plan):
    s=plan_rues(plan)
    for typ,x,z,w,e,a in plan["batiments"]:
        if not (260<x<1012 and 3358<z<4102): continue
        if typ=="arbre": w=e=3.12
        if typ=="toit": w+=.9; e+=.96
        s.reserver(Emprise(x,z,w,e,a,typ))
    return s
